# よく知られたCNNアーキテクチャ

### VGG-16

VGG-16は、2014年のImageNetトップ5分類で92.7%の精度を達成したネットワークです。次のような層構造を持っています。

![ImageNetの層](../../../../../translated_images/ja/vgg-16-arch1.d901a5583b3a51ba.webp)

ご覧のとおり、VGGは畳み込み層とプーリング層を順に重ねた、従来型のピラミッド構造に従っています。

![ImageNetのピラミッド構造](../../../../../translated_images/ja/vgg-16-arch.64ff2137f50dd49f.webp)

> 画像の出典： [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNetは、2015年にMicrosoft Researchが提案したモデルファミリーです。ResNetの主なアイデアは、 <strong>残差ブロック</strong>:

<img src="../../../../../translated_images/ja/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> 画像の出典： [この論文](https://arxiv.org/pdf/1512.03385.pdf)

恒等写像によるバイパスを使うのは、層に予測させる対象を <strong>差分</strong> 前の層の出力と残差ブロックの出力との間のものにするためです。そのため、「 <em>残差</em>. これらのブロックははるかに学習しやすく、多数のブロックを積み重ねることで、非常に深いネットワークを構築できます (最も一般的なバリエーションはResNet-50、ResNet-101、ResNet-152で、数字は層の数を表します).

このネットワークは、データセットに合わせて複雑さを調整できるものと考えることもできます。ネットワークの学習を始めた当初は重みの値が小さいため、信号の大部分は恒等写像のバイパス層を通ります。学習が進み、重みが大きくなるにつれて、ネットワークパラメーターの重要性が増し、学習画像を正しく分類するために必要な表現力に対応するよう、ネットワークが調整されます。

### Google Inception

Google Inceptionアーキテクチャはこのアイデアをさらに発展させ、各ネットワーク層を複数の異なる経路の組み合わせとして構成します。

<img src="../../../../../translated_images/ja/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> 画像の出典： [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

ここでは、1x1畳み込みの役割を強調する必要があります。最初は意味がないように思えるからです。なぜ1x1フィルターで画像を処理する必要があるのでしょうか。しかし、畳み込みフィルターは複数の深度チャネルにも適用されることを覚えておく必要があります (（元々はRGBの色チャネルで、後続の層では異なるフィルター用のチャネル）)。また、1x1畳み込みは、異なる学習可能な重みを使ってこれらの入力チャネルを混合するために使われます。これはダウンサンプリングとも (プーリングとも) 見なすことができます。

こちらに [わかりやすいブログ記事](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) があり、 [原論文](https://arxiv.org/pdf/1312.4400.pdf).

### もあります。

MobileNetは、サイズを抑えたモバイルデバイス向けのモデルファミリーです。リソースが限られていて、多少の精度を犠牲にできる場合に使ってください。その中核となるアイデアは、いわゆる <strong>深さ方向分離可能畳み込み</strong>, です。これは、空間畳み込みと深度チャネル上の1x1畳み込みを組み合わせて畳み込みフィルターを表現する方法です。パラメーター数が大幅に減るため、ネットワークのサイズが小さくなり、より少ないデータでも学習しやすくなります。

こちらに [MobileNetについてのわかりやすいブログ記事](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## まとめ

この単元では、コンピュータービジョンのニューラルネットワークの基盤となる概念、すなわち畳み込みネットワークについて学びました。画像分類、物体検出、さらには画像生成を担う実用的なアーキテクチャは、層を増やし、いくつかの追加の学習テクニックを加えたCNNを基盤としています。

## 🚀 チャレンジ

付属のノートブックの末尾には、より高い精度を得る方法についてのメモがあります。実験して、さらに高い精度を達成できるか試してみましょう。

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## 復習と自主学習

CNNはコンピュータービジョンのタスクに最もよく使われますが、固定サイズのパターンを抽出するのにも適しています。たとえば音を扱う場合、音声信号内の特定のパターンを探すためにCNNを使うこともできます。その場合、フィルターは1次元となり (このCNNは1D-CNNと呼ばれます。)また、動画内で起こる特定のイベントなど、多次元空間の特徴を抽出するために3D-CNNが使われることもあります。CNNは、時間経過に伴う特徴の変化に見られる特定のパターンを捉えることができます。CNNで実行できるその他のタスクについて復習し、自主学習しましょう。

## [課題](lab/README.md)

この演習では、さまざまな猫種と犬種を分類します。これらの画像はMNISTデータセットよりも複雑で、次元数も大きく、クラス数も10を超えています。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->