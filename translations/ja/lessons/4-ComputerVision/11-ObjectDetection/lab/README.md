# Hollywood Heads Datasetを使用した頭部検出

ラボ課題： [AI for Beginnersカリキュラム](https://github.com/microsoft/ai-for-beginners).

## 課題

監視カメラの映像ストリームに映る人数を数えることは、店舗の来客数やレストランの混雑時間などを推定するうえで重要な課題です。この課題を解決するには、さまざまな角度から人の頭部を検出できる必要があります。人の頭部を検出する物体検出モデルを学習させるには、 [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## データセット

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) には、ハリウッド映画の224,740フレームに注釈付けされた369,846個の人の頭部が含まれています。このデータセットは [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) 形式で提供されており、各画像には次のようなXML記述ファイルも用意されています。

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

このデータセットには、物体のクラスが1つだけあり `head`、各頭部のバウンディングボックスの座標が得られます。Pythonライブラリを使ってXMLを解析することも、 [このライブラリ](https://pypi.org/project/pascal-voc/) を使ってPASCAL VOC形式を直接扱うこともできます。

## 物体検出の学習 

次のいずれかの方法で物体検出モデルを学習させることができます。

* を使用して [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) とそのPython APIを使い、クラウド上でプログラムからモデルを学習させる方法。Custom Visionでは、モデルの学習に数百枚を超える画像を使用できないため、データセットを絞り込む必要がある場合があります。
* 次の [Kerasチュートリアル](https://keras.io/examples/vision/retinanet/) の例を使用してRetinaNetモデルを学習させる方法。
* を使用して [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvisionに組み込まれたモジュールを使用する方法。
* TorchVisionに付属する学習済み検出器をファインチューニングする方法。手順は [TorchVisionの物体検出ファインチューニングチュートリアル](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)で説明されています。これは、データセットの小さなサブセットで良好な結果を得る最も手早い方法です。 [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ノートブックでは、このような検出器の読み込みと実行方法を示しています。

## まとめ

物体検出は、産業分野で頻繁に求められるタスクです。物体検出に利用できるサービスもいくつかあります。 (たとえば [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))、物体検出の仕組みを理解し、自分でモデルを学習させられるようになることが重要です。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->