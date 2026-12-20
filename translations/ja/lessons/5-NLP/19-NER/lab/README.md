# NER

を対象としたラボ課題： [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## 課題

このラボでは、医療用語を対象とする固有表現認識モデルを訓練します。

## データセット

NERモデルを訓練するには、医療エンティティが適切にラベル付けされたデータセットが必要です。 [BC5CDRデータセット](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) には、1500本以上の論文から抽出された、疾患および化学物質のエンティティがラベル付けされています。データセットは、ウェブサイトに登録するとダウンロードできます。

BC5CDRデータセットは次のような形式です。

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

このデータセットでは、最初の2行に論文のタイトルと要約があり、その後に個々のエンティティと、タイトルと要約を合わせたテキスト内での開始位置と終了位置が記載されています。エンティティの種類に加えて、医療オントロジー内でのそのエンティティのオントロジーIDも得られます。

これをBIOエンコーディングに変換するPythonコードを書く必要があります。

## ネットワーク

NERへの最初の取り組みは、レッスン中に見た例のように、LSTMネットワークを使って行えます。しかし、NLPタスクでは、 [トランスフォーマーアーキテクチャ](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))、特に [BERT言語モデル](https://en.wikipedia.org/wiki/BERT_(language_model)) のほうがはるかに優れた結果を示します。事前学習済みのBERTモデルは言語の一般的な構造を理解しており、比較的小さなデータセットと少ない計算コストで特定のタスクに向けてファインチューニングできます。

医療分野へのNERの適用を予定しているため、医療テキストで訓練されたBERTモデルを使うのが妥当です。Microsoft Researchは、事前学習済みモデルを公開しており、そのモデルは [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (以前は *PubMedBERT*; と呼ばれていました。詳しくは [論文](https://arxiv.org/abs/2007.15779))をご覧ください。このモデルは、 [PubMed](https://pubmed.ncbi.nlm.nih.gov/) リポジトリの要約を使い、スクラッチから事前学習されました。

その <em>事実上の</em> トランスフォーマーモデルの訓練における標準は、 [Hugging Face Transformers](https://huggingface.co/) ライブラリです。また、BiomedBERTを含む、コミュニティが管理する事前学習済みモデルのリポジトリも備えています。このモデルの読み込みと使用には、数行のコードで十分です。

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

これにより、 `model` トークン分類タスク向けに構築されたモデル自体を、 `classes` クラス数と、 `tokenizer` 入力テキストをトークンに分割できるオブジェクトを取得できます。BiomedBERTのトークン化を考慮しながら、データセットをBIO形式に変換する必要があります。 [このPythonコードの一部](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) を参考にしてください。

## まとめ

このタスクは、大量の自然言語テキストからより多くの知見を得たい場合に直面する可能性の高い、実際のタスクに非常に近いものです。今回の場合、訓練したモデルを [COVID関連論文のデータセット](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) に適用し、どのような知見が得られるかを確認できます。 [このブログ記事](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) と [この論文](https://www.mdpi.com/2504-2289/6/1/4) では、NERを使って論文コーパスからどのような研究ができるかを説明しています。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->