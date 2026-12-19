# Skip-Gramモデルの学習

からのラボ課題 [AI for Beginnersカリキュラム](https://github.com/microsoft/ai-for-beginners).

## 課題

このラボでは、Skip-Gram手法を使ってWord2Vecモデルを学習させます。埋め込み層を持つネットワークを学習させ、 $N$トークン幅のSkip-Gramウィンドウ内にある近隣の単語を予測します。このレッスンの [コード](../CBoW-TF.ipynb)を使って、少し変更を加えてもかまいません。

## データセット

どの本を使ってもかまいません。無料のテキストが多数公開されている [Project Gutenberg](https://www.gutenberg.org/)などを利用できます。たとえば、こちらから [不思議の国のアリス](https://www.gutenberg.org/files/11/11-0.txt)) （Lewis Carroll作）を直接入手できます。または、次のコードを使って入手できるシェイクスピアの戯曲を使ってもかまいません。

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## 探究!

時間があり、このテーマをさらに深く学びたい場合は、次のことをいくつか試してみましょう。

* 埋め込みサイズは結果にどのような影響を与えますか？
* テキストのスタイルの違いは結果にどのような影響を与えますか？
* 大きく異なる種類の単語をいくつか選び、それぞれの類義語を見つけてベクトル表現を取得し、PCAを適用して次元を2つに削減し、2D空間にプロットしてみましょう。何かパターンが見えますか？

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->