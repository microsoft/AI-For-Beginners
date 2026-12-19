# 転移学習によるオックスフォードのペットの分類

ラボ課題： [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## 課題

すべてのペットを登録するペットホテル向けアプリケーションを開発する必要があると想像してください。このようなアプリケーションの優れた機能の一つは、写真から品種を自動的に判別することです。この課題では、 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) ペットデータセットの実際の画像を分類します。

## データセット

元の [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) ペットデータセットを使用します。このデータセットには、犬と猫の37種類の品種が含まれています。

データセットをダウンロードするには、次のコードスニペットを使用します：

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## ノートブックの開始

次を開いてラボを開始してください： [OxfordPets.ipynb](OxfordPets.ipynb)

## まとめ

転移学習と事前学習済みネットワークを使えば、実世界の画像分類問題を比較的容易に解決できます。しかし、事前学習済みネットワークがうまく機能するのは類似した種類の画像であり、まったく異なる画像の分類を始めると (たとえば医療画像)、結果ははるかに悪くなる可能性があります。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->