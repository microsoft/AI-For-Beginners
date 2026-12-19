# コンピュータビジョン入門

[コンピュータビジョン](https://wikipedia.org/wiki/Computer_vision) は、コンピューターがデジタル画像を高度に理解できるようにすることを目的とする分野です。これはかなり幅広い定義です。なぜなら、 <em>理解</em> には、画像内の物体を見つけることなど、さまざまな意味があるからです (<strong>物体検出</strong>)、何が起きているかを理解すること (<strong>イベント検出</strong>)、画像をテキストで説明すること、あるいはシーンを3Dで再構成することなどがあります。また、人間の画像に関する特別なタスクもあります。たとえば、年齢や感情の推定、顔の検出と識別、3D姿勢推定などです。

## [事前講義クイズ](https://ff-quizzes.netlify.app/en/ai/quiz/11)

コンピュータビジョンの最も単純なタスクの1つは <strong>画像分類</strong>.

コンピュータビジョンは、しばしばAIの一分野と見なされます。現在、コンピュータビジョンのタスクの大半はニューラルネットワークを使って解決されています。このセクションでは、コンピュータビジョンに使われる特殊な種類のニューラルネットワークについて詳しく学びます。 [畳み込みニューラルネットワーク](../07-ConvNets/README.md)について学びます。

ただし、画像をニューラルネットワークに渡す前に、多くの場合、いくつかのアルゴリズム手法を使って画像を改善するとよいでしょう。

画像処理に利用できるPythonライブラリはいくつかあります。

* **[imageio](https://imageio.readthedocs.io/en/stable/)** は、さまざまな画像形式の読み込み/や書き込みに使用できます。また、動画フレームを画像に変換する便利なツール、ffmpegもサポートしています。
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (（PILとも呼ばれます）) はより高機能で、モーフィングやパレット調整などの画像操作にも対応しています。
* **[OpenCV](https://opencv.org/)** は、C++で書かれた強力な画像処理ライブラリであり、 <em>デファクト</em> 画像処理の標準となっています。便利なPythonインターフェースもあります。
* **[dlib](http://dlib.net/)** は、コンピュータビジョンのアルゴリズムを含む、多くの機械学習アルゴリズムを実装したC++ライブラリです。Pythonインターフェースもあり、顔や顔のランドマークの検出など、難度の高いタスクに使用できます。

## OpenCV

[OpenCV](https://opencv.org/) は、 <em>デファクト</em> 画像処理の標準と見なされています。C++で実装された便利なアルゴリズムが数多く含まれています。PythonからOpenCVを呼び出すこともできます。

OpenCVを学ぶのに適した場所は [このLearn OpenCVコース](https://learnopencv.com/getting-started-with-opencv/)です。このカリキュラムの目的はOpenCVを学ぶことではなく、どのような場面で、どのように使えるかをいくつかの例で紹介することです。

### 画像の読み込み

Pythonでは画像をNumPy配列で簡単に表現できます。たとえば、320x200ピクセルのグレースケール画像は200x320の配列に格納され、同じサイズのカラー画像のshapeは200x320x3になります (（3つの色チャンネルの場合）)。画像を読み込むには、次のコードを使います。

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

従来、OpenCVではBGR (（Blue-Green-Red）) エンコーディングがカラー画像に使われますが、その他のPythonツールでは、より一般的なRGB (（Red-Green-Blue）)が使われます。画像を正しく表示するには、NumPy配列の次元を入れ替えるか、OpenCVの関数を呼び出して、RGB色空間に変換する必要があります。

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

同じ `cvtColor` 関数を使って、画像をグレースケールやHSV (（色相・彩度・明度）) 色空間に変換するなど、ほかの色空間変換も実行できます。

OpenCVを使って動画をフレームごとに読み込むこともできます。例は演習の [OpenCV Notebook](OpenCV.ipynb).

### 画像処理

ニューラルネットワークに画像を入力する前に、いくつかの前処理を適用するとよいでしょう。OpenCVでは、次のような多くの処理ができます。

* <strong>サイズ変更</strong> 次を使って画像の `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* <strong>ぼかし</strong> 次を使って画像を `im = cv2.medianBlur(im,3)` または `im = cv2.GaussianBlur(im, (3,3), 0)`
* 画像の <strong>明るさとコントラスト</strong> は、NumPy配列を操作することで変更できます。詳しくは、 [このStackoverflowの解説](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* を参照してください。 [二値化](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) を次の関数を呼び出して行う方法もあります。 `cv2.threshold`/`cv2.adaptiveThreshold` この方法は、明るさやコントラストを調整するより好ましい場合がよくあります。
* さまざまな [変換](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) を画像に適用する方法：
    - **[アフィン変換](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** は、画像内の3点の始点と終点が分かっている場合に、回転、サイズ変更、せん断を組み合わせるのに便利です。アフィン変換では平行線が平行に保たれます。
    - **[透視変換](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** は、画像内の4点の変換前と変換後の位置が分かっている場合に便利です。たとえば、スマートフォンのカメラで長方形の文書を斜めから撮影し、文書自体が長方形に見える画像を作りたい場合です。
* 画像内の動きを理解するには、次を使用します： **[オプティカルフロー](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## コンピュータビジョンの使用例

私たちの [OpenCV Notebook](OpenCV.ipynb)では、特定のタスクを実行するためにコンピュータビジョンを利用できる場面をいくつか紹介しています。

* <strong>点字本の写真の前処理</strong>. 二値化、特徴検出、透視変換、NumPy操作を使って、個々の点字記号を分離し、ニューラルネットワークによる後続の分類に利用する方法を紹介します。

![点字画像](../../../../../translated_images/ja/braille.341962ff76b1bd70.webp) | ![前処理済み点字画像](../../../../../translated_images/ja/braille-result.46530fea020b03c7.webp) | ![点字記号](../../../../../translated_images/ja/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> 画像出典： [OpenCV.ipynb](OpenCV.ipynb)

* <strong>フレーム差分を使った動画内の動きの検出</strong>. カメラが固定されている場合、カメラ映像の各フレームは互いによく似ているはずです。フレームは配列として表現されるため、連続する2つのフレームの配列を引き算するだけでピクセル差分が得られます。静止フレームでは差分は小さく、画像内で大きな動きがあると大きくなります。

![動画フレームとフレーム差分の画像](../../../../../translated_images/ja/frame-difference.706f805491a0883c.webp)

> 画像出典： [OpenCV.ipynb](OpenCV.ipynb)

* <strong>オプティカルフローを使った動きの検出</strong>. [オプティカルフロー](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) を使うと、動画フレーム内の個々のピクセルがどのように動くかを理解できます。オプティカルフローには2種類あります。

   - <strong>高密度オプティカルフロー</strong> 各ピクセルについて、その移動先を示すベクトル場を計算します
   - <strong>疎オプティカルフロー</strong> は、画像内の特徴的な特徴点をいくつか選ぶ方法に基づいています (（例：エッジ）)それらのフレームごとの軌跡を求めます。

![オプティカルフローの画像](../../../../../translated_images/ja/optical.1f4a94464579a83a.webp)

> 画像出典： [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ サンプルノートブック：OpenCV [OpenCVを実際に試す](OpenCV.ipynb)

OpenCV Notebook [を使って、OpenCVでいくつか実験してみましょう](OpenCV.ipynb)

## まとめ

動き検出や指先検出など、比較的複雑なタスクでも、コンピュータビジョンだけで解決できる場合があります。そのため、コンピュータビジョンの基本的な手法や、OpenCVなどのライブラリでできることを知っておくと非常に役立ちます。

## 🚀 チャレンジ

視聴して [この動画](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) AI Showで紹介されたCortic Tigersプロジェクトと、ロボットを介してコンピュータビジョンのタスクを民主化するために、どのようにブロックベースのソリューションを構築したかを学びましょう。この分野に新たな学習者が参加しやすくなるよう支援する、同様のプロジェクトについて調べてみましょう。

## [講義後クイズ](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## 復習と自主学習

オプティカルフローについてさらに読む [この優れたチュートリアルで](https://learnopencv.com/optical-flow-in-opencv/).

## [課題](lab/README.md)

この演習では、簡単なジェスチャーを含む動画を撮影し、オプティカルフローを使って次の動きを抽出します。/下/左/右

<img src="../../../../../translated_images/ja/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->