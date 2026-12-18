# Обнаружение голов людей с использованием набора данных Hollywood Heads

Лабораторное задание из [учебной программы «ИИ для начинающих»](https://github.com/microsoft/ai-for-beginners).

## Задание

Подсчёт количества людей на видеопотоке с камеры наблюдения — важная задача, которая позволяет оценить число посетителей в магазинах, часы пик в ресторане и т. д. Для её решения нужно уметь обнаруживать человеческие головы под разными углами. Для обучения модели обнаружения объектов обнаруживать человеческие головы можно использовать [набор данных Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Набор данных

[Набор данных Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) содержит 369 846 аннотированных человеческих голов на 224 740 кадрах из голливудских фильмов. Он представлен в формате [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , где для каждого изображения также есть файл описания XML, который выглядит так:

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

В этом наборе данных есть только один класс объектов `head`, а для каждой головы указаны координаты ограничивающей рамки. XML можно разобрать с помощью библиотек Python или использовать [эту библиотеку](https://pypi.org/project/pascal-voc/) для непосредственной работы с форматом PASCAL VOC.

## Обучение модели обнаружения объектов 

Модель обнаружения объектов можно обучить одним из следующих способов:

* Использовать пример из [руководства по Keras](https://keras.io/examples/vision/retinanet/) для обучения модели RetinaNet.
* Использовать модель [RetinaNet из torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Выполнить тонкую настройку предварительно обученного детектора из torchvision, как описано в [руководстве по тонкой настройке обнаружения объектов в TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). В ноутбуке [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) показано, как загрузить и запустить предварительно обученный детектор.

Раньше можно было использовать облачный сервис Azure Custom Vision, но Microsoft прекратит его поддержку 25 сентября 2028 года. Если вы уже используете этот сервис, ознакомьтесь с [рекомендациями по миграции](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) . Для описанных выше локальных способов облачная подписка не требуется.

## Итог

Обнаружение объектов часто требуется в промышленности. Понимание принципов его работы поможет оценивать и обучать модели для собственных данных.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->