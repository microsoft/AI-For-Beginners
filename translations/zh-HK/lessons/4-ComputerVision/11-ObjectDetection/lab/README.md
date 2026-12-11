# 使用 Hollywood Heads Dataset 進行頭部偵測

實驗作業，取材自 [AI for Beginners 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

在影片監控攝影機串流中計算人數是一項重要任務，可讓我們估算商店的訪客人數、餐廳的繁忙時段等。要完成這項任務，我們需要能夠從不同角度偵測人頭。要訓練物件偵測模型來偵測人頭，我們可以使用 [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## 資料集

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) 包含從荷里活電影的 224,740 個電影畫面中標註的 369,846 個人頭。資料集以 [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) 格式提供，每張圖片亦有一個 XML 描述檔，內容如下：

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

此資料集只有一個物件類別 `head`，而每個人頭都會提供其邊界框的座標。你可以使用 Python 程式庫解析 XML，或使用 [這個程式庫](https://pypi.org/project/pascal-voc/) 直接處理 PASCAL VOC 格式。

## 訓練物件偵測模型 

你可以透過以下其中一種方式訓練物件偵測模型：

* 使用 [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) 及其 Python API，以便在雲端以程式方式訓練模型。Custom Vision 無法使用超過數百張圖片來訓練模型，因此你可能需要限制資料集的大小。
* 使用 [Keras 教學課程](https://keras.io/examples/vision/retinanet/) 中的範例來訓練 RetinaNet 模型。
* 使用 [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision 內建的模組。
* 按照 [TorchVision 物件偵測微調教學課程](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)。這是在資料集的一小部分上快速取得理想結果的方法； [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) 筆記本示範如何載入及執行這類偵測器。

## 總結

物件偵測是業界經常需要處理的任務。雖然有一些服務可用於執行物件偵測 (例如 [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))，但了解物件偵測的運作方式並能夠訓練自己的模型，仍然十分重要。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->