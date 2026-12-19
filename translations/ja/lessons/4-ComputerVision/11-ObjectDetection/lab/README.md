# Hollywood Heads Datasetを使用した頭部検出

課題： [AI for Beginnersカリキュラム](https://github.com/microsoft/ai-for-beginners).

## 課題

監視カメラの映像ストリームから人物の数を数えることは、店舗への来客数やレストランの混雑する時間帯などを推定するうえで重要なタスクです。このタスクを解決するには、さまざまな角度から人の頭部を検出できる必要があります。人の頭部を検出する物体検出モデルを学習するには、 [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## データセット

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) には、ハリウッド映画の224,740フレームに注釈付けされた369,846個の人の頭部が含まれています。データは [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) 形式で提供されており、各画像には次のようなXML記述ファイルもあります。

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

このデータセットのオブジェクトクラスは `head`の1種類のみで、各頭部のバウンディングボックスの座標が得られます。XMLはPythonライブラリを使って解析するか、 [このライブラリ](https://pypi.org/project/pascal-voc/) を使ってPASCAL VOC形式を直接扱うことができます。

## 物体検出の学習 

以下のいずれかの方法で物体検出モデルを学習できます。

* 次の例を使用して、 [Kerasのチュートリアル](https://keras.io/examples/vision/retinanet/) に従い、RetinaNetモデルを学習する。
* 次のモデルを使用する： [torchvisionのRetinaNetモデル](https://pytorch.org/vision/stable/models/retinanet.html).
* Torchvisionの事前学習済み検出器をファインチューニングする方法。詳しくは、 [TorchVisionの物体検出ファインチューニングチュートリアル](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)を参照してください。次の [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ノートブックでは、事前学習済み検出器の読み込みと実行方法を示しています。

Azure Custom Visionもクラウドの選択肢でしたが、Microsoftは2028年9月25日にサービスを終了します。 [移行ガイダンス](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) を参照してください。すでに利用している場合は、上記のローカルな方法にクラウドのサブスクリプションは必要ありません。

## 要点

物体検出は、産業界で頻繁に必要とされます。その仕組みを理解することで、自分のデータに合わせたモデルの評価や学習ができるようになります。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->