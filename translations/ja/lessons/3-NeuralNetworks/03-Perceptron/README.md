# ニューラルネットワーク入門：パーセプトロン

## [講義前の小テスト](https://ff-quizzes.netlify.app/en/ai/quiz/5)

現代のニューラルネットワークに似たものを実装する最初期の試みの一つは、1957年にコーネル航空研究所のフランク・ローゼンブラットによって行われました。「Mark-1」と呼ばれるハードウェア実装で、三角形、正方形、円などの基本的な幾何学図形を認識するよう設計されていました。

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/ja/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/ja/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> 画像 [ウィキペディアより](https://en.wikipedia.org/wiki/Perceptron)

入力画像は20×20の光電セルアレイで表現されていたため、ニューラルネットワークには400個の入力と1つの二値出力がありました。単純なネットワークは1つのニューロンで構成されており、これは <strong>しきい値論理ユニット</strong>. とも呼ばれます。ニューラルネットワークの重みは、学習段階で手動調整が必要なポテンショメーターのような役割を果たしました。

> ✅ ポテンショメーターは、回路の抵抗をユーザーが調整できるようにする装置です。

> 当時、ニューヨーク・タイムズ紙はパーセプトロンについて次のように書いています。 *電子計算機の胚であり、 [the Navy] 歩き、話し、見て、書き、自分自身を複製し、その存在を意識できるようになると期待されている.*

## パーセプトロンモデル

モデルにN個の特徴量があるとすると、入力ベクトルのサイズはNになります。パーセプトロンは <strong>二値分類</strong> モデル、つまり入力データを2つのクラスに分類できます。入力ベクトルxごとに、クラスに応じてパーセプトロンの出力は+1または-1のいずれかになるとします。出力は次の式で計算されます。

y(x) = f(w<sup>T</sup>x)

ここで、fはステップ活性化関数です

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/ja/activation-func.b4924007c7ce7764.webp"/>

## パーセプトロンの学習

パーセプトロンを学習させるには、ほとんどの値を正しく分類する重みベクトルwを見つける必要があります。つまり、最小の <strong>誤差</strong>. を求めます。この誤差Eは、 <strong>パーセプトロン基準</strong> によって次のように定義されます。

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

ここで：

* 和は、誤分類となる学習データ点iについて計算されます
* x<sub>i</sub> は入力データであり、t<sub>i</sub> は負例と正例に応じて、それぞれ-1または+1です。

この基準は重みwの関数とみなされ、これを最小化する必要があります。多くの場合、 <strong>勾配降下法</strong> という手法が使われます。この手法では、初期重みw<sup>(0)</sup>から始め、各ステップで次の式に従って重みを更新します。

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

ここで、 &eta; は、いわゆる <strong>学習率</strong>, であり、 &nabla;E(w) は <strong>勾配</strong> を表します。勾配を計算すると、次の式が得られます。

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Pythonでのアルゴリズムは次のようになります。

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## まとめ

このレッスンでは、二値分類モデルであるパーセプトロンについて、また重みベクトルを使って学習させる方法について学びました。

## 🚀 チャレンジ

自分でパーセプトロンを作ってみたい場合は、 [2クラス平均パーセプトロンのコンポーネントリファレンス](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) を [Azure MLデザイナー](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [講義後の小テスト](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## 復習と自主学習

パーセプトロンを使って簡単な問題や実際の問題を解く方法を確認し、学習を続けるには、 [パーセプトロン](Perceptron.ipynb) ノートブックに進んでください。

こちらも興味深い [パーセプトロンに関する記事](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) です。

## [課題](lab/README.md)

このレッスンでは、二値分類タスク向けにパーセプトロンを実装し、手書きの数字2つを分類するために使いました。この演習では、数字の分類問題全体、つまり与えられた画像に最も当てはまる数字を判定する問題に取り組みます。

* [手順](lab/README.md)
* [ノートブック](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->