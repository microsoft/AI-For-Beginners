# セグメンテーション

以前、物体検出について学びました。物体検出では、物体の <em>バウンディングボックス</em>. を予測することで画像内の位置を特定できます。しかし、タスクによってはバウンディングボックスだけでなく、より正確な物体の位置特定が必要です。このタスクは  <strong>セグメンテーション</strong>.

## [講義前の小テスト](https://ff-quizzes.netlify.app/en/ai/quiz/23)

セグメンテーションは <strong>ピクセル分類</strong>, 一方、画像の <strong>各</strong> ピクセルのクラスを予測する必要があります (<em>背景</em> もクラスの1つです)。セグメンテーションの主なアルゴリズムは2つあります。

* <strong>セマンティックセグメンテーション</strong> はピクセルのクラスだけを示し、同じクラスに属する異なる物体を区別しません
* <strong>インスタンスセグメンテーション</strong> では、クラスを異なるインスタンスに分けます。

たとえば、インスタンスセグメンテーションではこれらの羊は別々の物体ですが、セマンティックセグメンテーションではすべての羊が1つのクラスとして表されます。

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/ja/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> 画像の出典： [こちらのブログ記事](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

セグメンテーションにはさまざまなニューラルネットワークのアーキテクチャがありますが、どれも同じ構造をしています。ある意味では、以前学んだオートエンコーダーに似ていますが、元の画像を復元するのではなく、 <strong>マスク</strong>. を生成することが目的です。そのため、セグメンテーションネットワークは次の部分で構成されます。

* <strong>エンコーダー</strong> は入力画像から特徴を抽出します
* <strong>デコーダー</strong> はそれらの特徴を <strong>マスク画像</strong>, に変換します。マスク画像は、クラス数に対応するチャンネル数を持ち、入力画像と同じサイズです。

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/ja/segm.92442f2cb42ff4fa.webp" width="80%">

> 画像の出典： [こちらの論文](https://arxiv.org/pdf/2001.05566.pdf)

セグメンテーションに使用する損失関数についても、特に触れておく必要があります。従来のオートエンコーダーでは、2つの画像間の類似度を測定する必要があり、そのために平均二乗誤差 (MSE) を使用できます。セグメンテーションでは、ターゲットのマスク画像内の各ピクセルがクラス番号を表し、 (第3次元に沿ってワンホットエンコードされています)。そのため、分類専用の損失関数である交差エントロピー損失を、全ピクセルにわたって平均して使用する必要があります。マスクが二値の場合は、 <strong>二値交差エントロピー損失</strong> (BCE) を使用します。

> ✅ ワンホットエンコーディングとは、クラスラベルをクラス数と同じ長さのベクトルに変換する方法です。 [こちらの記事](https://datagy.io/sklearn-one-hot-encode/) で、この手法について確認してください。

## 医用画像のセグメンテーション

このレッスンでは、ネットワークを学習させて、医療画像上のヒトの母斑 (ほくろとも呼ばれます) を認識させる方法を見ていきます。画像は、 [Mendonçaらによる2013年の論文](https://doi.org/10.1109/EMBC.2013.6610779)で紹介されているPH²皮膚鏡画像データベースから取得したものです。以前のアーカイブへのリンクは利用できません。また、現在認可されているダウンロード方法とその利用条件は確認されていません。作業を始める前に、いずれかのノートブックにあるデータセット設定の注意事項を確認してください。このデータセットには、典型的母斑、非典型的母斑、メラノーマの3クラスに分類された画像が200枚含まれています。すべての画像には、対応する <strong>マスク</strong> も含まれており、母斑の輪郭が示されています。

> ✅ この手法はこの種の医用画像に特に適していますが、ほかにどのような実世界の用途が考えられるでしょうか？

<img alt="navi" src="../../../../../translated_images/ja/navi.2f20b727910110ea.webp"/>

> PH²<sup>2</sup> データベースの画像

背景から任意の母斑をセグメント化するモデルを学習させます。

## ✍️ 演習：セマンティックセグメンテーション

以下のノートブックを開いて、さまざまなセマンティックセグメンテーションのアーキテクチャについて学び、実際に使ってみて、その動作を確認しましょう。

* [セマンティックセグメンテーション（PyTorch）](SemanticSegmentationPytorch.ipynb)
* [セマンティックセグメンテーション（TensorFlow）](SemanticSegmentationTF.ipynb)

## [講義後の小テスト](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## まとめ

セグメンテーションは画像分類における非常に強力な手法で、バウンディングボックスを超えてピクセル単位で分類できます。医用画像をはじめ、さまざまな用途で使われています。

## 🚀 課題

人体のセグメンテーションは、人の画像を使って行える一般的なタスクの1つです。ほかにも重要なタスクとして、 <strong>骨格検出</strong> や <strong>姿勢検出</strong>. があります。 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) ライブラリを試して、姿勢検出の活用方法を確認しましょう。

## 復習と自主学習

こちらの [Wikipediaの記事](https://wikipedia.org/wiki/Image_segmentation) では、この手法のさまざまな用途について概要を確認できます。この分野におけるインスタンスセグメンテーションとパノプティックセグメンテーションの下位分野について、自分でも調べてみましょう。

## [課題](lab/README.md)

この演習では、 <strong>人体のセグメンテーション</strong> を、Kaggleの [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) を使って試してみましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->