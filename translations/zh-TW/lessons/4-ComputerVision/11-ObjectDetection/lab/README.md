# 使用 Hollywood Heads Dataset 進行頭部偵測

實驗作業，取自 [AI 初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

在視訊監控攝影機串流中計算人數，是一項重要任務，可讓我們估算商店的訪客人數、餐廳的繁忙時段等。為了解決這項任務，我們需要能夠從不同角度偵測人頭。若要訓練能偵測人頭的物件偵測模型，我們可以使用 [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## 資料集

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) 包含 224,740 個好萊塢電影畫面中標註的 369,846 個人頭。資料集採用 [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) 格式，每張影像也都有一個類似以下內容的 XML 描述檔：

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

此資料集中只有一種物件類別 `head`，每個人頭都有其邊界框的座標。你可以使用 Python 函式庫解析 XML，或使用 [這個函式庫](https://pypi.org/project/pascal-voc/) 直接處理 PASCAL VOC 格式。

## 訓練物件偵測模型 

你可以透過以下其中一種方式訓練物件偵測模型：

* 使用 [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) 及其 Python API，在雲端以程式方式訓練模型。Custom Vision 可用於訓練模型的影像數量不超過數百張，因此你可能需要限制資料集的大小。
* 使用 [Keras 教學課程](https://keras.io/examples/vision/retinanet/) 中的範例來訓練 RetinaNet 模型。
* 使用 [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision 中內建的模組。
* 依照 [TorchVision 物件偵測微調教學課程](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)。這是在資料集小型子集中快速取得良好結果的方式； [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) 筆記本示範如何載入並執行這類偵測器。

## 重點摘要

物件偵測是業界經常需要執行的任務。雖然有些服務可用於執行物件偵測 (例如 [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))，但了解物件偵測的運作方式並能訓練自己的模型也很重要。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->