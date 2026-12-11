# Откриване на глави с помощта на набора от данни Hollywood Heads Dataset

Лабораторно задание от [Учебната програма „AI for Beginners“](https://github.com/microsoft/ai-for-beginners).

## Задача

Броенето на хората в потока от видеоизображения от камера за видеонаблюдение е важна задача, която ни позволява да оценим броя на посетителите в магазините, натоварените часове в ресторантите и т.н. За да решим тази задача, трябва да можем да откриваме човешки глави от различни ъгли. За да обучим модел за откриване на обекти да открива човешки глави, можем да използваме [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Наборът от данни

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) съдържа 369 846 анотирани човешки глави в 224 740 филмови кадъра от холивудски филми. Предоставен е във формат [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , в който за всяко изображение има и XML файл с описание, който изглежда така:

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

В този набор от данни има само един клас обекти `head`, а за всяка глава получавате координатите на ограничаващата кутия. Можете да обработвате XML с помощта на библиотеки на Python или да използвате [тази библиотека](https://pypi.org/project/pascal-voc/) за директна работа с формата PASCAL VOC.

## Обучение на модел за откриване на обекти 

Можете да обучите модел за откриване на обекти по един от следните начини:

* С помощта на [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) и неговия Python API за програмно обучение на модела в облака. Custom Vision не може да използва повече от няколкостотин изображения за обучението на модела, затова може да се наложи да ограничите набора от данни.
* Използване на примера от [урока за Keras](https://keras.io/examples/vision/retinanet/) за обучение на модела RetinaNet.
* Използване на [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) вградения модул в torchvision.
* Фино настройване на предварително обучен детектор от torchvision, както е описано в [урока за фино настройване на TorchVision Object Detection](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Това е най-бързият начин да постигнете добър резултат с малка подгрупа от набора от данни; бележникът [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) показва как да заредите и стартирате такъв детектор.

## Извод

Откриването на обекти е задача, която често се среща в индустрията. Макар че има някои услуги, които могат да се използват за откриване на обекти (като например [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), важно е да разбирате как работи откриването на обекти и да можете да обучавате собствени модели.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->