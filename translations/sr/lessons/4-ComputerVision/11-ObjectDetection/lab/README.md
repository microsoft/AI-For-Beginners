# Детекција глава помоћу скупа података Hollywood Heads

Лабораторијски задатак из [наставног програма AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Задатак

Бројање људи у видео-току са камере за видео-надзор важан је задатак који нам омогућава да проценимо број посетилаца у продавници, прометне сате у ресторану итд. Да бисмо решили овај задатак, треба да можемо да детектујемо људске главе из различитих углова. За обучавање модела за детекцију објеката ради детекције људских глава можемо да користимо [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Скуп података

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) садржи 369.846 људских глава означених у 224.740 кадрова холивудских филмова. Доступан је у формату [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , где за сваку слику постоји и XML датотека са описом, која изгледа овако:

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

У овом скупу података постоји само једна класа објеката `head`, а за сваку главу добијате координате граничног оквира. XML можете да рашчланите помоћу Python библиотека или да користите [ову библиотеку](https://pypi.org/project/pascal-voc/) за директан рад са форматом PASCAL VOC.

## Обучавање модела за детекцију објеката 

Модел за детекцију објеката можете да обучите на један од следећих начина:

* Коришћењем примера из [Keras упутства](https://keras.io/examples/vision/retinanet/) за обучавање модела RetinaNet.
* Коришћењем модела [RetinaNet из torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Финим подешавањем унапред обученог детектора из torchvision-а, као што је описано у [упутству TorchVision за фино подешавање детекције објеката](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Свеска [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) показује како да учитате и покренете унапред обучени детектор.

Azure Custom Vision је била још једна опција у облаку, али Microsoft ће је повући из употребе 25. септембра 2028. Погледајте [смернице за миграцију](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) ако је већ користите. За локалне приступе наведене изнад није потребна претплата на облак.

## Закључак

Детекција објеката је често потребна у индустрији. Разумевање њеног функционисања помаже вам да процените и обучите моделе за сопствене податке.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->