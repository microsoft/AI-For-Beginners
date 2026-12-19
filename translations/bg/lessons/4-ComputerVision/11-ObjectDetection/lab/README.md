# Откриване на глави с помощта на набора от данни Hollywood Heads

Лабораторно задание от [учебната програма „AI for Beginners“](https://github.com/microsoft/ai-for-beginners).

## Задача

Преброяването на хората във видеопоток от камера за видеонаблюдение е важна задача, която ни позволява да оценим броя на посетителите в магазини, натоварените часове в ресторант и т.н. За да решим тази задача, трябва да можем да откриваме човешки глави от различни ъгли. За да обучим модел за откриване на обекти, който открива човешки глави, можем да използваме [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Наборът от данни

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) съдържа 369 846 човешки глави, анотирани в 224 740 кадъра от холивудски филми. Предоставя се във формат [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) формат, в който за всяко изображение има и XML файл с описание, който изглежда така:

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

В този набор от данни има само един клас обекти `head`, а за всяка глава получавате координатите на ограждащата кутия. Можете да анализирате XML с помощта на библиотеки за Python или да използвате [тази библиотека](https://pypi.org/project/pascal-voc/) за директна работа с формата PASCAL VOC.

## Обучение на модел за откриване на обекти 

Можете да обучите модел за откриване на обекти по един от следните начини:

* Използвайте примера от [урока за Keras](https://keras.io/examples/vision/retinanet/) за обучение на модела RetinaNet.
* Използвайте [модела RetinaNet на torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Дообучете предварително обучен детектор от torchvision, както е описано в [урока за дообучаване на модели за откриване на обекти в TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Бележникът [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) показва как да заредите и стартирате предварително обучен детектор.

Azure Custom Vision беше друга облачна опция, но Microsoft ще я закрие на 25 септември 2028 г. Вижте [указанията за миграция](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) ако вече я използвате. Горните локални подходи не изискват абонамент за облачна услуга.

## Основни изводи

Откриването на обекти често е необходимо в индустрията. Разбирането на принципа му на работа ви помага да оценявате и обучавате модели за собствените си данни.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->