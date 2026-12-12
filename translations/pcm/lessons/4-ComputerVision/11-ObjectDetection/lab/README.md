# Head Detection using Hollywood Heads Dataset

Lab assignment wey come from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Task

To count how many people dey for video surveillance camera stream na important task wey go allow us estimate how many visitors dey enter shops, busy hours for restaurant, and so on. To solve this task, we need fit detect human heads from different angles. To train object detection model to detect human heads, we fit use [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## The Dataset

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) get 369,846 human heads wey dem mark for 224,740 movie frames from Hollywood movies. Dem provide am for [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) format, where each image get XML description file wey look like this:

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

For this dataset, na only one class of object dey `head`, and for each head, you go get the coordinates of the bounding box. You fit parse XML with Python libraries, or use [this library](https://pypi.org/project/pascal-voc/) to work directly with PASCAL VOC format.

## Training Object Detection 

You fit train object detection model with one of these ways:

* Use [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) and e Python API to train the model for cloud by program. Custom vision no go fit use more than a few hundred images to train the model, so you fit need limit the dataset.
* Use the example from [Keras tutorial](https://keras.io/examples/vision/retinanet/) to train RetinaNet model.
* Use [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) built-in module for torchvision.
* Fine-tune pretrained detector from torchvision, as dem describe for the [TorchVision Object Detection Finetuning tutorial](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Na the quickest way to get good result with small part of the dataset; the [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) notebook show how to load and run this kind detector.

## Wetin You Go Learn

Object detection na task wey industry dey need often. Even though some services fit help do object detection (like [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), e important make you understand how object detection dey work and fit train your own models.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->