# 物体検出

これまで扱ってきた画像分類モデルは、画像を入力として、MNISTの問題における「数字」クラスのようなカテゴリ結果を出力していました。しかし多くの場合、画像に物体が写っていると知るだけではなく、その正確な位置を特定したいと考えます。まさにこれが <strong>物体検出</strong>.

## [講義前クイズ](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![物体検出](../../../../../translated_images/ja/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> 画像出典： [YOLO v2のウェブサイト](https://pjreddie.com/darknet/yolov2/)

## 物体検出への単純なアプローチ

画像の中から猫を見つけたいとすると、物体検出への非常に単純なアプローチは次のとおりです。

1. 画像を複数のタイルに分割する
2. 各タイルに画像分類を実行する。
3. 十分に高い活性化を示すタイルに、対象の物体が含まれているとみなす。

![単純な物体検出](../../../../../translated_images/ja/naive-detection.e7f1ba220ccd08c6.webp)

> *画像出典： [演習ノートブック](ObjectDetection.ipynb)*

しかし、このアプローチは理想的とはほど遠く、物体のバウンディングボックスを非常に大まかにしか特定できません。より正確な位置を特定するには、何らかの <strong>回帰</strong> を使ってバウンディングボックスの座標を予測する必要があります。そのためには、専用のデータセットが必要です。

## 物体検出のための回帰

[このブログ記事](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) では、形状検出について分かりやすく紹介しています。

## 物体検出用データセット

このタスクでは、次のようなデータセットを利用できます。

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20クラス
* [COCO](http://cocodataset.org/#home) - Common Objects in Context。80クラス、バウンディングボックス、セグメンテーションマスク

![COCO](../../../../../translated_images/ja/coco-examples.71bc60380fa6cceb.webp)

## 物体検出の評価指標

### Intersection over Union

画像分類ではアルゴリズムの性能を簡単に測定できますが、物体検出では、クラスの正しさと、推定したバウンディングボックスの位置の精度の両方を測定する必要があります。後者には、いわゆる **Intersection over Union** (IoU)を使います。これは2つのボックス (または任意の2つの領域) がどの程度重なっているかを測定します。

![IoU](../../../../../translated_images/ja/iou_equation.9a4751d40fff4e11.webp)

> *図2、出典： [IoUについてのこちらの優れたブログ記事](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

考え方は単純です。2つの図形の共通部分の面積を、それらの和集合の面積で割ります。同一の領域同士ならIoUは1となり、まったく重ならない領域同士なら0になります。それ以外の場合は0から1の値になります。通常は、IoUが一定の値を超えるバウンディングボックスだけを対象にします。

### 平均適合率

あるクラスの物体 $C$ がどの程度正しく認識されるかを測定したいとします。そのためには、 <strong>平均適合率</strong> という指標を使います。次のように計算されます。

1. 検出しきい値に応じた精度を示すPrecision-Recall曲線を考える (0から1まで).
2. しきい値によって、画像内で検出される物体の数や、適合率と再現率の値が変わります。
3. 曲線は次のようになります。

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *画像出典： [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

あるクラスに対する平均適合率 $C$ は、この曲線の下の面積です。より正確には、通常、再現率の軸を10個の部分に分割し、それらすべての点で適合率を平均します。

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### APとIoU

IoUが一定の値を超える検出結果のみを対象にします。たとえば、PASCAL VOCデータセットでは通常、 $\mbox{IoU Threshold} = 0.5$ とします。一方、COCOではさまざまな値の $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *画像出典： [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### 平均平均適合率 - mAP

物体検出の主な評価指標は、 <strong>平均平均適合率</strong>, または **mAP**. と呼ばれます。これは、すべての物体クラスについて平均した平均適合率の値であり、場合によってはさらに $\mbox{IoU Threshold}$についても平均します。詳しい **mAP** の計算手順は、
[こちらのブログ記事](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)および [こちらのコード例](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Non-Maximum Suppression

検出器は通常、同じ物体に対して重なり合う複数のボックスを予測します。物体ごとに1つのボックスだけを残すため、ほとんどすべての検出器では最後に **Non-Maximum Suppression** (NMS):

1. ボックスを信頼度スコア順に並べ、最も高いものを残す。
2. 残したボックスとIoUがしきい値を超えて重なり合う、ほかのすべてのボックスを破棄する (たとえば0.5) - 同じ物体を表している可能性が高いためです。
3. 残ったボックスに対してこの手順を繰り返す。

別個の <strong>スコアしきい値</strong> を使うと、信頼度の低いボックスを除外できます。この2つのパラメーターを組み合わせることで、物体の見逃しと誤検出のトレードオフを調整できます。IoU、NMS、APは、 [PyTorchノートブック](ObjectDetectionPyTorch.ipynb).

## さまざまな物体検出アプローチ

物体検出アルゴリズムは、大きく2つの種類に分けられます。

* <strong>領域提案ネットワーク</strong> (R-CNN、Fast R-CNN、Faster R-CNN)です。主なアイデアは、 <strong>関心領域</strong> (ROI) を生成し、その領域にCNNを適用して、最大の活性化を探すことです。ROIをより賢い方法で生成する点を除けば、単純なアプローチに少し似ています。この種の手法の主な欠点の一つは、画像に対してCNN分類器を何度も実行する必要があるため、処理が遅いことです。
* **1回で処理する** (YOLO、SSD、RetinaNet) 手法です。これらのアーキテクチャでは、1回の処理でクラスとROIの両方を予測するようにネットワークを設計します。

### R-CNN：領域ベースのCNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) では [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) を使ってROI領域の階層構造を生成し、それをCNNの特徴抽出器とSVM分類器に入力して物体クラスを判定します。また、線形回帰によって <em>バウンディングボックス</em> の座標を判定します。 [公式論文](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ja/rcnn1.cae407020dfb1d1f.webp)

> *van de Sande et al. ICCV’11の画像*

![RCNN-1](../../../../../translated_images/ja/rcnn2.2d9530bb83516484.webp)

> *画像出典： [こちらのブログ](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

このアプローチはR-CNNに似ていますが、畳み込み層を適用した後に領域を定義します。

![FRCNN](../../../../../translated_images/ja/f-rcnn.3cda6d9bb4188875.webp)

> 画像出典： [公式論文](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

このアプローチの主なアイデアは、ニューラルネットワークを使ってROIを予測することです。これは *Region Proposal Network*. [という論文で提案されています。](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ja/faster-rcnn.8d46c099b87ef30a.webp)

> 画像出典： [公式論文](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN：領域ベースの全畳み込みネットワーク

このアルゴリズムはFaster R-CNNよりもさらに高速です。主な考え方は次のとおりです。

1. ResNet-101を使って特徴を抽出する
1. 特徴は次のものによって処理される <strong>位置感度スコアマップ</strong>. 各物体は $C$ クラスから成り、 $k\× k$ 個の領域に分割されます。物体の各部分を予測するように学習します。
1. 各部分について、 $k\× k$ 個の領域にわたって、すべてのネットワークが物体クラスに投票し、最も得票数の多いクラスを選択します。

![r-fcnの画像](../../../../../translated_images/ja/r-fcn.13eb88158b99a3da.webp)

> 画像出典： [公式論文](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLOはリアルタイムで動作する1パスのアルゴリズムです。主な考え方は次のとおりです。

 * 画像を $S\× S$ 個の領域に分割する
 * 各領域について、 **CNN** が次を予測する $n$ 個の物体候補、 <em>バウンディングボックス</em> の座標、および <em>信頼度</em>=<em>確率</em> * IoU。

 ![YOLO](../../../../../translated_images/ja/yolo.a2648ec82ee8bb4e.webp)

> 画像出典： [公式論文](https://arxiv.org/abs/1506.02640)

### その他のアルゴリズム

* RetinaNet： [公式論文](https://arxiv.org/abs/1708.02002)
   - [TorchvisionでのPyTorch実装](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras実装](https://github.com/fizyr/keras-retinanet)
   - [Keras SamplesでのRetinaNetによる物体検出](https://keras.io/examples/vision/retinanet/) Keras Samplesで
* SSD (Single Shot Detector): [公式論文](https://arxiv.org/abs/1512.02325)

### 最新の検出器

物体検出は急速に進歩している分野であり、上記のアーキテクチャは現在使われている手法の基礎となっています。

* その **YOLO** ファミリーは、初期バージョンから大きく進化を続けています (YOLOv2、v3、…に加え、継続的にメンテナンスされている [Ultralytics YOLO](https://docs.ultralytics.com/) モデル)。これらのモデルはリアルタイム用途で人気があり、数行のPythonコードだけで簡単に利用できます。
* **DETR** ([の論文](https://arxiv.org/abs/2005.12872)) では、Transformerを使って固定サイズの <em>集合</em> を直接予測するため、NMSや人手で設計した領域提案を必要としません。事前学習済みのDETRモデルは、 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) ライブラリで利用できます。
* COCOで学習したFaster R-CNN、RetinaNet、SSDなどの事前学習済み検出器は、 [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)ですぐに利用できます。実際には、こうしたモデルから始めて、自分のデータでファインチューニングすることがよくあります。

## ✍️ 演習：物体検出

次のノートブックで学習を続けましょう。

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - タイルに基づく単純なアプローチと、Kerasでのシンプルなバウンディングボックス回帰モデル。
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU、非最大抑制、平均適合率を一から実装し、事前学習済み物体検出器を実際の画像に対して実行します。 `torchvision` を使って

## まとめ

このレッスンでは、物体検出を実現するさまざまな方法を一気に見てきました!

## 🚀 チャレンジ

YOLOに関する以下の記事やノートブックを読み、自分でも試してみましょう

* [分かりやすいブログ記事](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) YOLOを解説する
 * [公式サイト](https://pjreddie.com/darknet/yolo/)
 * Yolo： [Keras実装](https://github.com/experiencor/keras-yolo2), [ステップごとのノートブック](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2： [Keras実装](https://github.com/experiencor/keras-yolo2), [ステップごとのノートブック](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [講義後クイズ](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## 復習と自主学習

* [物体検出](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana著
* [物体検出アルゴリズムの優れた比較](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [物体検出のための深層学習アルゴリズムのレビュー](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [基本的な物体検出アルゴリズムを段階的に解説](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [物体検出のためのFaster R-CNNのPython実装](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [課題：物体検出](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->