# How dem dey detect heads with Hollywood Heads Dataset

Lab Assignment from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Wetin You Go Do

To count how many people dey for video surveillance camera stream na important work wey go help us estimate how many visitors dey enter shops, wetin be busy hours for restaurant, and so on. To solve dis work, we need fit detect human heads from different angles. To train object detection model make e detect human heads, we fit use [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Di Dataset

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) get 369,846 human heads wey dem mark for 224,740 movie frames from Hollywood movies. Dem provide am for [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) format, where each image get XML description file wey look like dis:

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

For dis dataset, na only one class of objects dey `head`, and for each head, you go get the coordinates of the bounding box. You fit parse XML with Python libraries, or use [dis library](https://pypi.org/project/pascal-voc/) to work directly with PASCAL VOC format.

## Training Object Detection 

You fit train object detection model with one of these methods:

* Use the example from [Keras tutorial](https://keras.io/examples/vision/retinanet/) to train RetinaNet model.
* Use the [torchvision RetinaNet model](https://pytorch.org/vision/stable/models/retinanet.html).
* Fine-tune pretrained detector from torchvision, as dem describe for the [TorchVision Object Detection Finetuning tutorial](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Di [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) notebook show how to load and run pretrained detector.

Azure Custom Vision na another cloud option, but Microsoft go retire am on September 25, 2028. See the [guidez for migration](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) if you don already dey use am. The local methods above no need cloud subscription.

## Wetin to Remember

Industry dey often need object detection. If you understand how e work, e go help you evaluate and train models for your own data.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->