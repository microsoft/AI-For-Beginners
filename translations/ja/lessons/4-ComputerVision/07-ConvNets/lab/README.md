# ペットの顔の分類

ラボ課題： [AI for Beginnersカリキュラム](https://github.com/microsoft/ai-for-beginners).

## 課題

すべてのペットを登録するペット保育施設向けアプリケーションを開発するとします。このようなアプリケーションの優れた機能の一つは、写真から品種を自動で判別することです。これはニューラルネットワークを使って実現できます。

異なる品種の猫と犬を分類する畳み込みニューラルネットワークを、 **Pet Faces** データセットを使って学習させる必要があります。

## データセット

使用するのは [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/)で、37種類の異なる品種の犬と猫の画像が含まれています。

![今回扱うデータセット](../../../../../../translated_images/ja/data.50b2a9d5484bdbf0.webp)

データセットをダウンロードするには、次のコードスニペットを使います：

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**注意:** Oxford-IIIT Pet Datasetの画像はファイル名で整理されています (例： `Abyssinian_1.jpg`, `Bengal_2.jpg`)。ノートブックには、分類しやすいように画像を品種ごとのサブディレクトリに整理するコードが含まれています。

## ノートブックの開始

ラボを始めるには、 [PetFaces.ipynb](PetFaces.ipynb)

## まとめ

比較的複雑な画像分類の問題を一から解決しました! クラスの数はかなり多かったものの、妥当な精度を達成できました! また、トップk精度を測定するのも理にかなっています。人間にとっても明確に区別しにくいクラスがあり、混同しやすいためです。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->