# 使用 Hollywood Heads Dataset 进行头部检测

来自 [AI 初学者课程](https://github.com/microsoft/ai-for-beginners).

## 任务

对视频监控摄像头画面中的人数进行计数是一项重要任务，它可以帮助我们估算商店的访客人数、餐厅的繁忙时段等。要解决这项任务，我们需要能够从不同角度检测人头。为了训练能够检测人头的目标检测模型，我们可以使用 [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## 数据集

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) 包含从好莱坞电影的 224,740 个电影画面中标注的 369,846 个人头。数据集采用 [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) 格式提供，其中每张图像还附有一个 XML 描述文件，内容如下所示：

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

在此数据集中，只有一个目标类别 `head`，并且每个人头都对应一个边界框坐标。你可以使用 Python 库解析 XML，也可以使用 [这个库](https://pypi.org/project/pascal-voc/) 直接处理 PASCAL VOC 格式。

## 训练目标检测模型 

你可以通过以下任一方式训练目标检测模型：

* 使用 [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) 及其 Python API，以编程方式在云端训练模型。Custom Vision 一次最多只能使用几百张图像来训练模型，因此你可能需要缩小数据集。
* 使用来自 [Keras 教程](https://keras.io/examples/vision/retinanet/) 的示例来训练 RetinaNet 模型。
* 使用 [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision 中的内置模块。
* 按照 [TorchVision 目标检测微调教程](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)中所述，对 torchvision 中的预训练检测器进行微调。这是在数据集的一个小子集上快速获得良好结果的方式； [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) 笔记本展示了如何加载并运行此类检测器。

## 要点

目标检测是工业领域经常需要的一项任务。虽然有一些服务可用于执行目标检测， (例如 [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))，但了解目标检测的工作原理并能够训练自己的模型非常重要。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->