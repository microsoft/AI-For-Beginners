# 言語モデリング

Word2VecやGloVeなどのセマンティック埋め込みは、実際には次への第一歩です <strong>言語モデリング</strong> —何らかの形で <em>理解</em> (または <em>表現する</em>) 言語の性質を。

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ai/quiz/29)

言語モデリングの基本的な考え方は、ラベルのないデータセットを使って教師なしでモデルを学習させることです。これは重要です。ラベルのないテキストは膨大にありますが、ラベル付きテキストの量は、ラベル付けにかけられる労力によって常に限られるからです。多くの場合、次のような言語モデルを構築できます。 <strong>欠落した単語を予測する</strong> テキスト内のランダムな単語を簡単にマスクし、それを学習サンプルとして使えるためです。

## 埋め込みの学習

これまでの例では事前学習済みのセマンティック埋め込みを使いましたが、これらの埋め込みをどのように学習できるかを見るのも興味深いことです。いくつかの方法が考えられます。

* **Nグラム** 言語モデリング。直前のN個のトークンを見てトークンを予測します (Nグラム)
* <strong>連続バッグオブワーズ</strong> (CBoW)では、中央のトークンを予測します $W_0$ トークン列の中の $W_{-N}$, ..., $W_N$.
* **Skip-gram**, 近傍のトークンの集合を予測します {$W_{-N},\ドット、W_{-1}, W_1,\ドット、 W_N$} 中央のトークンから $W_0$.

![単語をベクトルに変換する論文の画像](../../../../../translated_images/ja/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> 画像の出典： [この論文](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ 例題ノートブック：CBoWモデルの学習

次のノートブックで学習を続けましょう。

* [TensorFlowでCBoW Word2Vecを学習する](CBoW-TF.ipynb)
* [PyTorchでCBoW Word2Vecを学習する](CBoW-PyTorch.ipynb)

## GensimでWord2VecとFastTextを学習する

自分で学習ループを書いたら、ループを処理してくれるライブラリも試してみましょう。 [GensimでWord2VecとFastTextを学習する](Embeddings-Gensim.ipynb)このノートブックは、もともと@pravin-pythonが提供したもので、AG NewsでCBoW、skip-gram、FastTextの埋め込みを学習します。類似語の調査、ベクトルの可視化、保存と再読み込みを行い、ニュース分類器で固定埋め込みとファインチューニングした埋め込みを比較します。

Gensim 4.4.0ではPython 3.11または3.12を使用してください。このノートブックの [依存関係](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) は別の環境にインストールしてください。このファイルではNumPy 1.26.4とSciPy 1.17.1を一緒に使用します。Linux DockerでCPUのみを使った全実行は、2026-12-12にPython 3.11.18で143秒、Python 3.12.16で151秒かかりました。CPUは4個に制限し、データと学習の設定はデフォルトを使用しています。これらは実測値であり、時間の上限ではありません。ほかのマシンではさらに時間がかかることがあります。このノートブックでは、既知の単語がない記事をどのように処理するかを説明しています。

## まとめ

前回のレッスンでは、単語埋め込みが魔法のように機能することを見ました! 単語埋め込みの学習はそれほど複雑な作業ではないと分かったので、必要に応じて、特定の分野のテキストを使って独自の単語埋め込みを学習できるはずです。 

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## 復習と自主学習

* [言語モデリングに関するPyTorch公式チュートリアル](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Word2Vecモデルの学習に関するTensorFlow公式チュートリアル](https://www.TensorFlow.org/tutorials/text/word2vec).
* こちらの [Gensim Word2Vecのドキュメント](https://radimrehurek.com/gensim/models/word2vec.html) で、ライブラリの学習パラメーターを確認してください。

## 🚀 [課題：Skip-Gramモデルを学習する](lab/README.md)

演習では、このレッスンのコードを変更し、CBoWの代わりにskip-gramモデルを学習することに挑戦します。 [詳細を読む](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->