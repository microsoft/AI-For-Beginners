# ニューラルネットワーク入門

![ニューラルネットワーク入門の内容を落書きでまとめた図](../../../../translated_images/ja/ai-neuralnetworks.1c687ae40bc86e83.webp)

導入で説明したように、知能を実現する方法の一つは、 <strong>コンピュータモデル</strong> または <strong>人工脳</strong>. を訓練することです。20世紀半ば以降、研究者たちはさまざまな数学モデルを試し、近年になってこのアプローチが非常に有効であることが証明されました。脳のこうした数学モデルは、 <strong>ニューラルネットワーク</strong>.

> ニューラルネットワークは、 <em>人工ニューラルネットワーク</em>, と呼ばれることもあります。これは、実際のニューロンのネットワークではなく、モデルについて話していることを示すためです。

## 機械学習

ニューラルネットワークは、より大きな分野である <strong>機械学習</strong>, の一部です。その目的は、データを使って、問題を解決できるコンピュータモデルを訓練することです。機械学習は人工知能の大部分を占めますが、このカリキュラムでは従来の機械学習は扱いません。

> 別の **[初心者向け機械学習](http://github.com/microsoft/ml-for-beginners)** カリキュラムで、従来の機械学習について詳しく学びましょう。

機械学習では、いくつかのデータ例からなるデータセット **X**, と、それに対応する出力値 **Y**. があると仮定します。データ例は多くの場合、次元数が N のベクトルで、 <strong>特徴量</strong>, から構成されます。また、出力は <strong>ラベル</strong>.

と呼ばれます。最も一般的な2つの機械学習の問題を考えます。

* <strong>分類</strong>, 入力オブジェクトを2つ以上のクラスに分類する問題です。
* <strong>回帰</strong>, 入力サンプルごとに数値を予測する問題です。

> 入力と出力をテンソルで表す場合、入力データセットはサイズが M&times;N の行列です。ここで M はサンプル数、N は特徴量の数です。出力ラベル Y はサイズ M のベクトルです。

このカリキュラムでは、ニューラルネットワークモデルのみを扱います。

## ニューロンのモデル

生物学から、私たちの脳が神経細胞、すなわち (ニューロン)で構成されており、それぞれに複数の「入力」、すなわち (樹状突起) と単一の「出力」、すなわち (軸索)があることがわかっています。樹状突起と軸索はどちらも電気信号を伝導でき、それらの間の結合はシナプスとして知られ、神経伝達物質によって調節されるさまざまな伝導度を示します。

![ニューロンのモデル](../../../../translated_images/ja/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![ニューロンのモデル](../../../../translated_images/ja/artneuron.1a5daa88d20ebe6f.webp)
----|----
実際のニューロン *([画像](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) （Wikipediaより）)* | 人工ニューロン *(著者による画像)*

したがって、最も単純なニューロンの数学モデルは、複数の入力 X<sub>1</sub>、...、X<sub>N</sub> と出力 Y、および一連の重み W<sub>1</sub>、...、W<sub>N</sub>を含みます。出力は次のように計算されます。

<img src="../../../../translated_images/ja/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

ここで f は何らかの非線形 <strong>活性化関数</strong>.

> 初期のニューロンモデルは、古典的な論文 [神経活動に内在する考えの論理計算](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) で、1943年にWarren McCullockとWalter Pittsによって説明されました。Donald Hebbは著書『[行動の組織化：神経心理学的理論](https://books.google.com/books?id=VNetYrB8EBoC)』で、こうしたネットワークを訓練する方法を提案しました。

## このセクションの内容

このセクションでは、次の内容を学びます。
* [パーセプトロン](03-Perceptron/README.md)は、2クラス分類のための最も初期のニューラルネットワークモデルの一つです。
* [多層ネットワーク](04-OwnFramework/README.md) と、それに対応するノートブック [独自のフレームワークの構築方法](04-OwnFramework/OwnFramework.ipynb)
* [ニューラルネットワークフレームワーク](05-Frameworks/README.md)と、次のノートブック [PyTorch](05-Frameworks/IntroPyTorch.ipynb) および [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [過学習](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->