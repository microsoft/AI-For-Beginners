# 使用 Hollywood Heads Dataset 進行頭部偵測

實驗作業，選自 [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## 任務

透過影片監控攝影機串流計算人數是一項重要任務，可讓我們估算商店的訪客人數、餐廳的繁忙時段等。要完成這項任務，我們需要能夠從不同角度偵測人頭。若要訓練物件偵測模型來偵測人頭，可以使用 [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## 資料集

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) 包含從好萊塢電影的 224,740 個影格中標註的 369,846 個人頭。資料集採用 [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) 格式提供，每張圖片亦附有一個 XML 描述檔，內容如下：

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

此資料集只有一個物件類別 `head`，而且會提供每個頭部邊界框的座標。你可以使用 Python 程式庫剖析 XML，或使用 [此程式庫](https://pypi.org/project/pascal-voc/) 直接處理 PASCAL VOC 格式。

## 訓練物件偵測模型 

你可以透過以下其中一種方式訓練物件偵測模型：

* 使用 [Keras 教學課程](https://keras.io/examples/vision/retinanet/) 訓練 RetinaNet 模型。
* 使用 [torchvision RetinaNet 模型](https://pytorch.org/vision/stable/models/retinanet.html).
* 按照 [TorchVision 物件偵測微調教學課程](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)所述，微調 torchvision 的預訓練偵測器。 [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) 筆記本示範如何載入及執行預訓練偵測器。

Azure Custom Vision 曾是另一個雲端選項，但 Microsoft 將於 2028 年 9 月 25 日將其停用。如需了解詳情，請參閱 [遷移指引](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) （如果你已在使用此服務）。上述本機方案不需要雲端訂閱。

## 重點

物件偵測在業界經常派上用場。了解其運作方式，有助你評估模型，並使用自己的資料訓練模型。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->