# 人体セグメンテーション

「AI for Beginners」カリキュラムの [実習課題](https://github.com/microsoft/ai-for-beginners).

## 課題

これは通常、 <strong>クロマキー</strong> 技術を用いて行います。人物を均一な色の背景の前で撮影し、その背景を取り除きます。この実習では、人物のシルエットを切り抜くニューラルネットワークモデルを学習させます。

## データセット

今回は、Kaggleの [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) を使用します。Kaggleからデータセットを手動でダウンロードしてください。

## ノートブックの開始

ノートブックを開いて実習を始めましょう： [BodySegmentation.ipynb](BodySegmentation.ipynb)

## まとめ

人物画像を使って行える一般的なタスクの一つが、人体セグメンテーションです。ほかの重要なタスクには、 <strong>骨格検出</strong> や <strong>姿勢推定</strong>. 詳しくは [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) ライブラリを調べて、これらのタスクをどのように実装できるか確認しましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->