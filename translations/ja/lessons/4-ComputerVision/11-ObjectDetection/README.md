# 物体検出

これまで扱ってきた画像分類モデルは、画像を入力として受け取り、MNISTの問題における「数字」のクラスのようなカテゴリ分類結果を出力していました。しかし、多くの場合、画像に物体が写っていると知るだけでは不十分で、その正確な位置も特定したいと考えます。まさにそれを実現するのが <strong>物体検出</strong>.

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![物体検出](../../../../../translated_images/ja/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> 画像の出典： [YOLO v2のウェブサイト](https://pjreddie.com/darknet/yolov2/)

## 物体検出の素朴な方法

画像の中から猫を見つけたいとします。物体検出の非常に素朴な方法として、次のようなものが考えられます。

1. 画像を複数のタイルに分割する
2. 各タイルに画像分類を適用する。
3. 十分に高い活性化が得られたタイルには、対象の物体が含まれているとみなす。

![素朴な物体検出](../../../../../translated_images/ja/naive-detection.e7f1ba220ccd08c6.webp)

> *画像の出典： [演習用ノートブック](ObjectDetection.ipynb)*

しかし、この方法は理想的とは言えません。アルゴリズムが物体のバウンディングボックスを非常に不正確にしか特定できないからです。位置をより正確に特定するには、何らかの <strong>回帰</strong> を実行してバウンディングボックスの座標を予測する必要があり、そのためには専用のデータセットが必要です。

## 物体検出のための回帰

[このブログ記事](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) では、図形検出について分かりやすく解説しています。

## 物体検出用データセット

このタスクでは、次のようなデータセットを利用できます。

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) — 20クラス
* [COCO](http://cocodataset.org/#home) — Common Objects in Context。80クラス、バウンディングボックス、セグメンテーションマスク

![COCO](../../../../../translated_images/ja/coco-examples.71bc60380fa6cceb.webp)

## 物体検出の評価指標

### Intersection over Union

画像分類ではアルゴリズムの性能を簡単に測定できますが、物体検出ではクラスの正しさと、推定されたバウンディングボックスの位置の精度の両方を測定する必要があります。後者には、いわゆる **Intersection over Union** (IoU)を使います。これは、2つのボックス、 (または任意の2つの領域) がどれほど重なっているかを測定します。

![IoU](../../../../../translated_images/ja/iou_equation.9a4751d40fff4e11.webp)

> *図2の出典： [IoUに関するこちらの優れたブログ記事](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

考え方はシンプルです。2つの図形の交差部分の面積を、それらの和集合の面積で割ります。同一の領域同士ならIoUは1、完全に離れている領域同士なら0になります。それ以外の場合、値は0から1の間になります。通常、IoUが一定の値を超えるバウンディングボックスだけを対象とします。

### Average Precision

ある物体クラス $C$ の認識性能を測定したいとします。そのために、次のように計算される **Average Precision** 指標を使用します。

1. Precision-Recall曲線が、検出しきい値に応じた精度を示すことを考えます (0から1までの).
2. しきい値に応じて、画像内で検出される物体の数が変わり、適合率と再現率の値も異なります。
3. 曲線は次のようになります。

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *画像の出典： [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

クラス $C$ のAverage Precisionは、この曲線の下の面積です。より正確には、通常、再現率の軸を10個の区間に分割し、それらすべての点での適合率を平均します。

$$
AP = {1\以上}\総和_{i=0}^{10}\mbox{適合率}(\mbox{再現率}={i\以下})
$$

### APとIoU

IoUが一定の値を超える検出だけを対象とします。たとえば、PASCAL VOCデータセットでは通常、 $\mbox{IoUしきい値} = 0.5$ を使用します。一方、COCOでは異なる値の $\mbox{IoUしきい値}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *画像の出典： [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision — mAP

物体検出の主な指標は、 **Mean Average Precision**, または **mAP**. と呼ばれます。これは、すべての物体クラスにわたるAverage Precisionの平均値であり、場合によっては $\mbox{IoUしきい値}$についても平均します。より詳しい **mAP** の計算方法は、
[こちらのブログ記事](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)と、 [こちらのコード例](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## 非最大値抑制

検出器は通常、同じ物体に対して重なり合う複数のボックスを予測します。物体ごとに1つだけを残すため、ほぼすべての検出器は最後に <strong>非最大値抑制</strong> (NMS):

1. 信頼度スコアでボックスを並べ替え、最も高いものを残す。
2. 残りのボックスのうち、残したボックスとのIoUがしきい値を超えるものをすべて除外する (たとえば0.5) — それらはおそらく同じ物体を表しています。
3. 残ったボックスについて同じ手順を繰り返す。

別の <strong>スコアしきい値</strong> によって、信頼度の低いボックスを除外します。この2つのパラメーターを組み合わせることで、物体の見逃しと誤検出のトレードオフを調整できます。IoU、NMS、APは、 [PyTorchのノートブック](ObjectDetectionPyTorch.ipynb).

## で自分で実装できます。

物体検出のさまざまな手法

* **物体検出アルゴリズムは、大きく2種類に分けられます。** (領域提案ネットワーク)（R-CNN、Fast R-CNN、Faster R-CNN）です。主な考え方は、 <strong>関心領域</strong> (（ROI）) を生成し、その領域にCNNを適用して最大の活性化を探すことです。ROIをより巧妙な方法で生成する点を除けば、素朴な方法と少し似ています。こうした手法の主な欠点の1つは、画像に対してCNN分類器を何度も実行する必要があるため、処理が遅いことです。
* <strong>ワンパス</strong> (YOLO、SSD、RetinaNet) 方式です。これらのアーキテクチャでは、1回の処理でクラスとROIの両方を予測するようにネットワークを設計します。

### R-CNN：領域ベースのCNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) では [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) を使ってROI領域の階層構造を生成します。それらをCNNの特徴抽出器とSVM分類器に入力して物体クラスを特定し、線形回帰によって <em>バウンディングボックスの</em> 座標を特定します。 [公式論文](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ja/rcnn1.cae407020dfb1d1f.webp)

> *van de Sandeら、ICCV’11の画像*

![RCNN-1](../../../../../translated_images/ja/rcnn2.2d9530bb83516484.webp)

> *画像の出典： [こちらのブログ](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN — Fast R-CNN

この手法はR-CNNに似ていますが、畳み込み層を適用した後に領域を定義します。

![FRCNN](../../../../../translated_images/ja/f-rcnn.3cda6d9bb4188875.webp)

> 画像の出典： [公式論文](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

この手法の主な考え方は、ニューラルネットワークを使ってROI、いわゆる <em>領域提案ネットワーク</em>. [を予測することです。論文：](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ja/faster-rcnn.8d46c099b87ef30a.webp)

> 画像の出典： [公式論文](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN：領域ベースの全畳み込みネットワーク

このアルゴリズムはFaster R-CNNよりもさらに高速です。主な考え方は次のとおりです。

1. ResNet-101を使って特徴を抽出する
1. 特徴は <strong>位置感応スコアマップ</strong>. によって処理する。それぞれの物体クラス $C$ を $k\× k$ 個の領域に分割し、物体の各部分を予測するように学習する。
1. 各部分について、 $k\× k$ 個の領域のすべてのネットワークが物体クラスに投票し、得票数が最大のクラスを選択する。

![r-fcnの画像](../../../../../translated_images/ja/r-fcn.13eb88158b99a3da.webp)

> 画像の出典： [公式論文](https://arxiv.org/abs/1605.06409)

### YOLO — You Only Look Once

YOLOはリアルタイムで動作するワンパスアルゴリズムです。主な考え方は次のとおりです。

 * 画像を $S\× S$ 個の領域に分割する
 * 各領域について、 **CNNが** 次を予測する。 $n$ 個の候補物体、 <em>バウンディングボックスの</em> 座標と <em>信頼度</em>=*確率、* * およびIoU。

 ![YOLO](../../../../../translated_images/ja/yolo.a2648ec82ee8bb4e.webp)

> 画像の出典： [公式論文](https://arxiv.org/abs/1506.02640)

### その他のアルゴリズム

* RetinaNet： [公式論文](https://arxiv.org/abs/1708.02002)
   - [TorchvisionでのPyTorch実装](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras実装](https://github.com/fizyr/keras-retinanet) (歴史的な実装。2023年3月以降更新されていません)
   - [Keras SamplesのRetinaNetによる物体検出](https://keras.io/examples/vision/retinanet/) Keras Samples内
* SSD (Single Shot Detector): [公式論文](https://arxiv.org/abs/1512.02325)

### 最新の検出器

物体検出は急速に進歩している分野であり、上記のアーキテクチャは現在使われている手法の基盤となっています。

* その **YOLO** ファミリーは、初期バージョン以降も進化を続けており、 (YOLOv2、v3、…、そして現在も保守されている [Ultralytics YOLO](https://docs.ultralytics.com/) モデルがあります)。これらのモデルはリアルタイムアプリケーションで人気があり、Pythonを数行書くだけで簡単に利用できます。
* **DETR** ([の論文](https://arxiv.org/abs/2005.12872)) では、Transformerを使って固定サイズの <em>集合</em> としてボックスを直接予測するため、NMSや人手で設計した領域提案が不要です。事前学習済みのDETRモデルは、 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) ライブラリで利用できます。
* COCOで学習した事前学習済みのFaster R-CNN、RetinaNet、SSDなどの検出器は、 [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)でそのまま利用できます。実際には、こうしたモデルを使い始め、自分のデータでファインチューニングすることがよくあります。

## ✍️ 演習：物体検出

次のノートブックで学習を続けましょう。

* [ObjectDetection.ipynb](ObjectDetection.ipynb) — タイルに基づく素朴な方法と、Kerasによるシンプルなバウンディングボックス回帰モデル。
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) — IoU、非最大値抑制、Average Precisionを一から実装し、事前学習済みの物体検出器を実際の画像 `torchvision` に対して実行します。

## まとめ

このレッスンでは、物体検出を実現するさまざまな方法を一気に概観しました!

## 🚀 チャレンジ

YOLOに関する以下の記事とノートブックを読んでみましょう。これらは歴史的な資料で、初期のYOLOとYOLOv2を扱い、Keras 2およびTensorFlow 1時代のコードを使用しています。2023年以降更新されていないため、実行するのではなく、考え方を理解するために読んでください。自分で検出器を試す場合は、事前学習済みのtorchvisionモデルを [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) または現在も保守されている [Ultralytics YOLO](https://docs.ultralytics.com/models/) モデルを使ってください。

* [優れたブログ記事](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) YOLOを解説 (2018)
 * [公式サイト](https://pjreddie.com/darknet/yolo/)
 * YOLO： [Keras実装](https://github.com/experiencor/keras-yolo2) (歴史的な実装。最終更新は2023年3月), [ステップごとの解説ノートブック](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2： [Keras実装](https://github.com/experiencor/keras-yolo2) (歴史的な実装), [ステップごとの解説ノートブック](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## 復習と自主学習

* [物体検出](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana著
* [物体検出アルゴリズムの優れた比較](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [物体検出のための深層学習アルゴリズムのレビュー](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [基本的な物体検出アルゴリズムを段階的に解説する入門](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [物体検出のための Faster R-CNN の Python 実装](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [課題：物体検出](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->