# Обнаружение голов с использованием набора данных Hollywood Heads

Практическое задание из учебной программы [ИИ для начинающих](https://github.com/microsoft/ai-for-beginners).

## Задание

Подсчёт количества людей на видеопотоке с камеры наблюдения — важная задача, которая позволяет оценить число посетителей в магазинах, определить часы пик в ресторане и т. д. Для её решения необходимо уметь обнаруживать человеческие головы под разными углами. Для обучения модели обнаружения объектов распознавать человеческие головы можно использовать [набор данных Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Набор данных

[Набор данных Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) содержит 369 846 размеченных человеческих голов на 224 740 кадрах из голливудских фильмов. Данные представлены в формате [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ; для каждого изображения также имеется XML-файл описания, который выглядит так:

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

В этом наборе данных есть только один класс объектов `head`, а для каждой головы указаны координаты ограничивающей рамки. XML можно разобрать с помощью библиотек Python или воспользоваться [этой библиотекой](https://pypi.org/project/pascal-voc/) , чтобы напрямую работать с форматом PASCAL VOC.

## Обучение модели обнаружения объектов 

Обучить модель обнаружения объектов можно одним из следующих способов:

* С помощью [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) и его Python API можно программно обучить модель в облаке. Custom Vision не сможет использовать для обучения модели более нескольких сотен изображений, поэтому, возможно, потребуется ограничить набор данных.
* Использовать пример из [руководства по Keras](https://keras.io/examples/vision/retinanet/) для обучения модели RetinaNet.
* Использовать [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) встроенный модуль в torchvision.
* Тонкая настройка предварительно обученного детектора из torchvision, как описано в [руководстве по тонкой настройке обнаружения объектов в TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Это самый быстрый способ получить хороший результат на небольшой части набора данных; в блокноте [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) показано, как загрузить и запустить такой детектор.

## Главное

Обнаружение объектов — задача, которая часто требуется в промышленности. Хотя для обнаружения объектов можно использовать некоторые сервисы (например, [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), важно понимать, как работает обнаружение объектов, и уметь обучать собственные модели.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->