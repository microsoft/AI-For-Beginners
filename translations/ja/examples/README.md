# 初心者向けAIのサンプル

ようこそ! このディレクトリには、AIと機械学習を始めるのに役立つ、シンプルで単独で実行できるサンプルが含まれています。各サンプルは、詳しいコメントと手順ごとの説明を添えた、初心者にもわかりやすい内容になっています。

## 📚 サンプル一覧

| サンプル | 説明 | 難易度 | 前提知識 |
|---------|-------------|------------|---------------|
| [Hello AI World](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | 初めてのAIプログラム — シンプルなパターン認識 | ⭐ 初級 | Pythonの基礎 |
| [シンプルなニューラルネットワーク](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | ニューラルネットワークをゼロから構築する | ⭐⭐ 初級+ | Python、基本的な数学 |
| [画像分類器](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | 学習済みモデルで画像を分類する | ⭐⭐ 初級+ | Python、numpy |
| [テキストの感情分析](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | テキストの感情を分析する (肯定的/否定的) | ⭐⭐ 初級+ | Python |

## 🚀 はじめに

### 前提条件

Pythonがインストールされていることを確認してください (3.8以上を推奨)。必要なパッケージをインストールします：

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

または、メインカリキュラムのconda環境を使用してください：

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### サンプルの実行

**Pythonスクリプトの場合 (.pyファイル):**
```bash
python 01-hello-ai-world.py
```

**Jupyterノートブックの場合 (.ipynbファイル):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 学習の進め方

次の順番でサンプルを進めることをおすすめします：

1. **まずは「Hello AI World"** - パターン認識の基礎を学ぶ
2. <strong>シンプルなニューラルネットワークを構築する</strong> - ニューラルネットワークの仕組みを理解する
3. <strong>画像分類器を試す</strong> - 実際の画像でAIの動作を見る
4. <strong>テキストの感情を分析する</strong> - 自然言語処理を学ぶ

## 💡 初心者向けのヒント

- <strong>コードのコメントをよく読みましょう</strong> - 各行の処理内容が説明されています
- **いろいろ試してみましょう!** - 値を変えて、何が起きるか確認してみましょう
- <strong>すべてを理解できなくても心配いりません</strong> - 学ぶには時間がかかります
- <strong>質問しましょう</strong> - 次を利用してください： [ディスカッション掲示板](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 次のステップ

これらのサンプルを終えたら、カリキュラム全体に進みましょう：
- [AI入門](../lessons/1-Intro/README.md)
- [ニューラルネットワーク](../lessons/3-NeuralNetworks/README.md)
- [コンピュータービジョン](../lessons/4-ComputerVision/README.md)
- [自然言語処理](../lessons/5-NLP/README.md)

## 🤝 貢献

これらのサンプルが役に立ちましたか？改善にご協力ください：
- 問題を報告する、または改善案を提案する
- 初心者向けのサンプルを追加する
- ドキュメントやコメントを改善する

---

*誰もがかつては初心者でした。楽しく学びましょう! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->