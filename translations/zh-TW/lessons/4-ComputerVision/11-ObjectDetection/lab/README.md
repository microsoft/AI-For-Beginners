# 使用 Hollywood Heads Dataset 進行頭部偵測

來自 [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## 任務

計算監視攝影機影片串流中的人數是一項重要任務，可讓我們估算商店的訪客人數、餐廳的尖峰時段等。若要解決這項任務，我們需要能從不同角度偵測人頭。若要訓練物件偵測模型來偵測人頭，我們可以使用 [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## 資料集

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) 包含來自好萊塢電影的 224,740 個電影畫格中，標註的 369,846 個人頭。資料集採用 [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) 格式，其中每張影像也都有一個 XML 描述檔，內容如下：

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

在此資料集中，物件只有一個類別 `head`，每個人頭都附有邊界框座標。你可以使用 Python 程式庫剖析 XML，或使用 [這個程式庫](https://pypi.org/project/pascal-voc/) 直接處理 PASCAL VOC 格式。

## 訓練物件偵測模型 

你可以使用下列其中一種方式訓練物件偵測模型：

* 使用 [Keras 教學課程](https://keras.io/examples/vision/retinanet/) 中的範例來訓練 RetinaNet 模型。
* 使用 [torchvision RetinaNet 模型](https://pytorch.org/vision/stable/models/retinanet.html).
* 依照 [TorchVision 物件偵測微調教學課程](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)中的說明，微調 torchvision 的預訓練偵測器。 [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) 筆記本示範如何載入並執行預訓練偵測器。

Azure Custom Vision 曾是另一種雲端選項，但 Microsoft 將於 2028 年 9 月 25 日停止提供此服務。如果你已在使用，請參閱 [遷移指南](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) 。上述本機方法不需要雲端訂閱。

## 重點摘要

物件偵測在業界經常派上用場。了解其運作方式，有助於你評估並訓練適用於自有資料的模型。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->